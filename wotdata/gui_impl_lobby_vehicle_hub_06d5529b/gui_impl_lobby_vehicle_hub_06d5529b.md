# gui.impl.lobby.vehicle_hub runtime API

- Module: gui.impl.lobby.vehicle_hub
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:47Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ArmorState", 
    "GFNotificationTemplates", 
    "ModulesState", 
    "OverviewState", 
    "PerkAvailableNotification", 
    "R", 
    "StatsState", 
    "VehSkillTreeInitialState", 
    "VehSkillTreePrestigeState", 
    "VehSkillTreeProgressionState", 
    "VehSkillTreeState", 
    "VehicleHubCtx", 
    "absolute_import", 
    "camera_mover", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "registerGamefaceNotifications", 
    "sound_constants", 
    "states", 
    "sub_presenters", 
    "vehicle_hub_characteristics_presenter", 
    "vehicle_hub_main_view", 
    "vehicle_hub_wallet_presenter"
  ]
}

### gui.impl.lobby.vehicle_hub.ArmorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_showVideo", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

### gui.impl.lobby.vehicle_hub.ArmorState._showVideo

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.ArmorState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.ArmorState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.ArmorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.GFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CHALLENGES_CHALLENGE_COMPLETED_NOTIFICATION", 
    "CHALLENGES_FAIL_NOTIFICATION", 
    "CHALLENGES_MISSION_COMPLETED_NOTIFICATION", 
    "CHALLENGES_SHIELD_USED_NOTIFICATION", 
    "CHALLENGES_START_NOTIFICATION", 
    "FREE_XP_VEHICLE_OBTAINED_NOTIFICATION", 
    "SENIORITY_AWARD_MANUAL_CLAIM_NOTIFICATION", 
    "SENIORITY_AWARD_TOKENS_NOTIFICATION", 
    "SENIORITY_AWARD_VEHICLE_SELECTION_NOTIFICATION", 
    "SKILL_TREE_PERK_AVAILABLE_NOTIFICATION", 
    "TEST_GF_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_hub.ModulesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_onEntered", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

### gui.impl.lobby.vehicle_hub.ModulesState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.ModulesState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.ModulesState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.ModulesState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.OverviewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PerkAvailableNotification__isButtonDisabled", 
    "_PerkAvailableNotification__itemsCache", 
    "_PerkAvailableNotification__onClose", 
    "_PerkAvailableNotification__onGoToProgression", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "onPrbEntitySwitched", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__isButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__onGoToProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_skill_tree/notifications/perk_available_notification.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

### gui.impl.lobby.vehicle_hub.StatsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

### gui.impl.lobby.vehicle_hub.StatsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.StatsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.StatsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.StatsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VehSkillTreeInitialState__itemsCache", 
    "_onEntered"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

### gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "SUB_TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

### gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "SUB_TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

### gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.VehSkillTreeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

### gui.impl.lobby.vehicle_hub.VehSkillTreeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.VehSkillTreeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/states.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.VehicleHubCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleHubCtx(intCD, vehicleStrCD, style, outfit)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "intCD", 
    "outfit", 
    "style", 
    "vehicleStrCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.vehicle_hub.VehicleHubCtx._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.VehicleHubCtx._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleHubCtx object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.VehicleHubCtx._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleHubCtx object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.VehicleHubCtx.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

### gui.impl.lobby.vehicle_hub.VehicleHubCtx.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

### gui.impl.lobby.vehicle_hub.VehicleHubCtx.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

### gui.impl.lobby.vehicle_hub.VehicleHubCtx.vehicleStrCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

### gui.impl.lobby.vehicle_hub.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/__init__.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/__init__.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/__init__.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gamefaceNotifications"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.vehicle_hub.ArmorState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.ArmorState._showVideo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ArmorState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.ArmorState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ArmorState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.ModulesState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.ModulesState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ModulesState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.ModulesState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ModulesState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.OverviewState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__isButtonDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__onGoToProgression (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification._update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onUnitPlayerRemoved (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.PerkAvailableNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.StatsState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.StatsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.StatsState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.StatsState._onExited (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.StatsState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehSkillTreeState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.VehSkillTreeState.registerStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.VehSkillTreeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.VehicleHubCtx._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.VehicleHubCtx._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.VehicleHubCtx._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.VehicleHubCtx.intCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.VehicleHubCtx.outfit (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.VehicleHubCtx.style (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.VehicleHubCtx.vehicleStrCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub — IMPORTS → gui.impl.lobby.vehicle_hub.camera_mover (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub — IMPORTS → gui.impl.lobby.vehicle_hub.sound_constants (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub — IMPORTS → gui.impl.lobby.vehicle_hub.states (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub — IMPORTS → gui.impl.lobby.vehicle_hub.sub_presenters (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub — IMPORTS → gui.impl.lobby.vehicle_hub.vehicle_hub_characteristics_presenter (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub — IMPORTS → gui.impl.lobby.vehicle_hub.vehicle_hub_main_view (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub — IMPORTS → gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:47Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 48 relationships.
