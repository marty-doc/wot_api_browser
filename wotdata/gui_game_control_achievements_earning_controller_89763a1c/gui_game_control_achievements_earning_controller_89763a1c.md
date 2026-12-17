# gui.game_control.achievements_earning_controller runtime API

- Module: gui.game_control.achievements_earning_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:14Z
- Symbols: 222
- Resources: 0

## Runtime symbols

### gui.game_control.achievements_earning_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "Achievements20EarningController", 
    "BigWorld", 
    "Command", 
    "CommandBuilder", 
    "CommandQueueManager", 
    "EVENT_BUS_SCOPE", 
    "EarningAnimationCommand", 
    "IAchievements20EarningController", 
    "IAchievementsController", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "ISystemMessages", 
    "LOG_DEBUG_DEV", 
    "LUI_RULES", 
    "NotificationCommand", 
    "PrintCommand", 
    "R", 
    "RewardScreenCommand", 
    "SCH_CLIENT_MSG_TYPE", 
    "SFWindow", 
    "TimeStampUpdateCommand", 
    "VIEW_ALIAS", 
    "WindowImpl", 
    "WindowLayer", 
    "WindowStatus", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "getAchievementsEarnedBeforeTime", 
    "getBonusTuples", 
    "partial", 
    "replace_none_kwargs", 
    "showAdvancedAchievementsRewardView", 
    "typing"
  ]
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_Achievements20EarningController__ACTIVE_WINDOW_STATUSES", 
    "_Achievements20EarningController__HIGH_PRIORITY_WINDOWS", 
    "_Achievements20EarningController__HIGH_PRIORITY_WULF_WINDOWS", 
    "_Achievements20EarningController__RESTRICTED_LAYERS", 
    "_Achievements20EarningController__achievementsEarned", 
    "_Achievements20EarningController__addControllerListeners", 
    "_Achievements20EarningController__addFlowListeners", 
    "_Achievements20EarningController__advAchmntCtrl", 
    "_Achievements20EarningController__clearQueue", 
    "_Achievements20EarningController__commandBuilder", 
    "_Achievements20EarningController__commandQueueManager", 
    "_Achievements20EarningController__diffToCommands", 
    "_Achievements20EarningController__getDossierDescr", 
    "_Achievements20EarningController__guiLoader", 
    "_Achievements20EarningController__isEarningLockedByLayer", 
    "_Achievements20EarningController__isEarningLockedByViews", 
    "_Achievements20EarningController__lobbyContext", 
    "_Achievements20EarningController__onAchievementsEarned", 
    "_Achievements20EarningController__onArenaCreated", 
    "_Achievements20EarningController__onWindowStatusChanged", 
    "_Achievements20EarningController__removeControllerListeners", 
    "_Achievements20EarningController__removeFlowListeners", 
    "_Achievements20EarningController__settingsCore", 
    "_Achievements20EarningController__stop", 
    "fini", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAchievements20EarningController"
  ]
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__achievementsEarned

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__addControllerListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__addFlowListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__clearQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__diffToCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__getDossierDescr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__isEarningLockedByLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__isEarningLockedByViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onAchievementsEarned

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__removeControllerListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__removeFlowListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Achievements20EarningController.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Command

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Command__isReleased", 
    "_Command__receiver", 
    "execute", 
    "isReleased", 
    "release", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.Command.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Command", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Command.isReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Command", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.Command.release

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Command", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.achievements_earning_controller.Command.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.Command", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_CommandBuilder__advAchmntCtrl", 
    "_CommandBuilder__limitedUICtrl", 
    "_CommandBuilder__settingsCore", 
    "_createAchievementDataDebugCommand", 
    "_createDebugMessageCommand", 
    "_createEarningAnimationCommand", 
    "_createNotificationCommand", 
    "_createRewardScreenCommand", 
    "_createTimeStampUpdateCommand", 
    "_getMultipleText", 
    "_getNewAchievementIterator", 
    "_getTrophyText", 
    "_isMultiple", 
    "_isTrophy", 
    "createEarnAchievementChain"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.CommandBuilder._createAchievementDataDebugCommand

- Kind: method
- Signature: (self, receiver, achievementData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "receiver", 
      "achievementData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._createDebugMessageCommand

- Kind: method
- Signature: (self, receiver, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "receiver", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._createEarningAnimationCommand

- Kind: method
- Signature: (self, receiver, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "receiver", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._createNotificationCommand

- Kind: method
- Signature: (self, receiver, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "receiver", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._createRewardScreenCommand

- Kind: method
- Signature: (self, receiver, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "receiver", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._createTimeStampUpdateCommand

- Kind: method
- Signature: (self, receiver, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "receiver", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._getMultipleText

- Kind: method
- Signature: (self, isMultiple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMultiple"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._getNewAchievementIterator

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._getTrophyText

- Kind: method
- Signature: (self, isTrophy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTrophy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._isMultiple

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder._isTrophy

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandBuilder.createEarnAchievementChain

- Kind: method
- Signature: (self, receiver, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "receiver", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandQueueManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CommandQueueManager__commandChains", 
    "_CommandQueueManager__commandQueue", 
    "_CommandQueueManager__currentCommand", 
    "_CommandQueueManager__isPaused", 
    "executeNextCommand", 
    "pause", 
    "pushChain", 
    "resume", 
    "saveCurrentChainTimestamp", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.CommandQueueManager.executeNextCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandQueueManager.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandQueueManager.pushChain

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandQueueManager.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandQueueManager.saveCurrentChainTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.CommandQueueManager.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.EarningAnimationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EarningAnimationCommand__data", 
    "_EarningAnimationCommand__isMultiple", 
    "_EarningAnimationCommand__isTrophy", 
    "execute", 
    "stop"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

### gui.game_control.achievements_earning_controller.EarningAnimationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.EarningAnimationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.EarningAnimationCommand.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.EarningAnimationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievements20EarningController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.achievements_earning_controller.IAchievements20EarningController.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievements20EarningController.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getAchievementByID

- Kind: method
- Signature: (self, achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IAchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

### gui.game_control.achievements_earning_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.game_control.achievements_earning_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

### gui.game_control.achievements_earning_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

### gui.game_control.achievements_earning_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

### gui.game_control.achievements_earning_controller.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

### gui.game_control.achievements_earning_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

### gui.game_control.achievements_earning_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

### gui.game_control.achievements_earning_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.achievements_earning_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

### gui.game_control.achievements_earning_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

### gui.game_control.achievements_earning_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

### gui.game_control.achievements_earning_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

### gui.game_control.achievements_earning_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

### gui.game_control.achievements_earning_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages"
}

### gui.game_control.achievements_earning_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.achievements_earning_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.achievements_earning_controller.NotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NotificationCommand__body", 
    "_NotificationCommand__header", 
    "_NotificationCommand__isMultiple", 
    "_NotificationCommand__isTrophy", 
    "_NotificationCommand__systemMessages", 
    "_NotificationCommand__targetData", 
    "execute"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

### gui.game_control.achievements_earning_controller.NotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.NotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.PrintCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PrintCommand__message", 
    "execute"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

### gui.game_control.achievements_earning_controller.PrintCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.PrintCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.RewardScreenCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RewardScreenCommand__bonusTuples", 
    "execute"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

### gui.game_control.achievements_earning_controller.RewardScreenCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.RewardScreenCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.SFWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.game_control.achievements_earning_controller.SFWindow._SFWindow__onViewDispose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.SFWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.SFWindow.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

### gui.game_control.achievements_earning_controller.SFWindow.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.SFWindow.isParamsEqual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "loadParams", 
      "scope", 
      "fireEvent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "0", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.achievements_earning_controller.SFWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.SFWindow.loadParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

### gui.game_control.achievements_earning_controller.SFWindow.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.SFWindow.setViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.SFWindow.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

### gui.game_control.achievements_earning_controller.SFWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.achievements_earning_controller.SFWindow.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

### gui.game_control.achievements_earning_controller.TimeStampUpdateCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TimeStampUpdateCommand__settingsCore", 
    "_TimeStampUpdateCommand__timestamp", 
    "execute", 
    "saveTimestamp"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

### gui.game_control.achievements_earning_controller.TimeStampUpdateCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.TimeStampUpdateCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.TimeStampUpdateCommand.saveTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.TimeStampUpdateCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/achievements_earning_controller.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.game_control.achievements_earning_controller.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.game_control.achievements_earning_controller.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

### gui.game_control.achievements_earning_controller.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

### gui.game_control.achievements_earning_controller.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.achievements_earning_controller.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.achievements_earning_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.game_control.achievements_earning_controller.getAchievementsEarnedBeforeTime

- Kind: function
- Signature: (dossierDescr, requestedTimestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dossierDescr", 
      "requestedTimestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.getBonusTuples

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievements", 
      "hideInvisible", 
      "sort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.achievements_earning_controller.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.achievements_earning_controller.showAdvancedAchievementsRewardView

- Kind: function
- Signature: (bonusTuples, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusTuples"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2850, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__achievementsEarned (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__addControllerListeners (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__addFlowListeners (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__clearQueue (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__diffToCommands (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__getDossierDescr (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__isEarningLockedByLayer (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__isEarningLockedByViews (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onAchievementsEarned (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onArenaCreated (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onWindowStatusChanged (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__removeControllerListeners (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__removeFlowListeners (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__stop (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController.fini (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController.onDisconnected (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController.onLobbyInited (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController.pause (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Achievements20EarningController.resume (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController — INHERITS → skeletons.gui.game_control.IAchievements20EarningController (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._createAchievementDataDebugCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._createDebugMessageCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._createEarningAnimationCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._createNotificationCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._createRewardScreenCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._createTimeStampUpdateCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._getMultipleText (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._getNewAchievementIterator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._getTrophyText (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._isMultiple (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder._isTrophy (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandBuilder.createEarnAchievementChain (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.CommandQueueManager — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandQueueManager.executeNextCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandQueueManager.pause (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandQueueManager.pushChain (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandQueueManager.resume (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandQueueManager.saveCurrentChainTimestamp (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager — DECLARES_METHOD → gui.game_control.achievements_earning_controller.CommandQueueManager.stop (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.Command — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Command.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Command — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Command.isReleased (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Command — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Command.release (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Command — DECLARES_METHOD → gui.game_control.achievements_earning_controller.Command.stop (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Command — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.EarningAnimationCommand — DECLARES_METHOD → gui.game_control.achievements_earning_controller.EarningAnimationCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.EarningAnimationCommand — DECLARES_METHOD → gui.game_control.achievements_earning_controller.EarningAnimationCommand.stop (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.EarningAnimationCommand — INHERITS → gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IAchievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievements20EarningController.pause (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievements20EarningController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievements20EarningController.resume (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievements20EarningController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getAchievementByID (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getCurrentScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getProgress (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getShowHint (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getTotalScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IAchievementsController.setShowHint (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IItemsCache — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IItemsCache — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IItemsCache — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IItemsCache — DECLARES_METHOD → gui.game_control.achievements_earning_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ILimitedUIController.isInited (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ILimitedUIController.version (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.achievements_earning_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISystemMessages — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.NotificationCommand — DECLARES_METHOD → gui.game_control.achievements_earning_controller.NotificationCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.NotificationCommand — INHERITS → gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.PrintCommand — DECLARES_METHOD → gui.game_control.achievements_earning_controller.PrintCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.PrintCommand — INHERITS → gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.RewardScreenCommand — DECLARES_METHOD → gui.game_control.achievements_earning_controller.RewardScreenCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.RewardScreenCommand — INHERITS → gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_METHOD → gui.game_control.achievements_earning_controller.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_METHOD → gui.game_control.achievements_earning_controller.SFWindow._finalize (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_METHOD → gui.game_control.achievements_earning_controller.SFWindow.getName (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_METHOD → gui.game_control.achievements_earning_controller.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_METHOD → gui.game_control.achievements_earning_controller.SFWindow.load (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_METHOD → gui.game_control.achievements_earning_controller.SFWindow.setContent (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_METHOD → gui.game_control.achievements_earning_controller.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_METHOD → gui.game_control.achievements_earning_controller.SFWindow.wait (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.SFWindow.content (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.SFWindow.loadParams (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.SFWindow.showingStatus (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.SFWindow — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.SFWindow.windowStatus (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.SFWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.TimeStampUpdateCommand — DECLARES_METHOD → gui.game_control.achievements_earning_controller.TimeStampUpdateCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.TimeStampUpdateCommand — DECLARES_METHOD → gui.game_control.achievements_earning_controller.TimeStampUpdateCommand.saveTimestamp (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.TimeStampUpdateCommand — INHERITS → gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_METHOD → gui.game_control.achievements_earning_controller.WindowImpl._onClosed (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_METHOD → gui.game_control.achievements_earning_controller.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_METHOD → gui.game_control.achievements_earning_controller.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_METHOD → gui.game_control.achievements_earning_controller.WindowImpl._onMinimize (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_METHOD → gui.game_control.achievements_earning_controller.WindowImpl.cascade (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_METHOD → gui.game_control.achievements_earning_controller.WindowImpl.center (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_METHOD → gui.game_control.achievements_earning_controller.WindowImpl.move (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.WindowImpl.area (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.WindowImpl — DECLARES_PROPERTY → gui.game_control.achievements_earning_controller.WindowImpl.windowModel (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.achievements_earning_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:14Z | runtime_introspection | Read-only REPL inventory: 222 symbols and 221 relationships.
