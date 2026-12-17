# visual_script_client runtime API

- Module: visual_script_client
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:07Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### visual_script_client

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ASPECT", 
    "AbilityContextClient", 
    "EntityContextClient", 
    "IS_UE_EDITOR", 
    "IS_VS_EDITOR", 
    "SoundNotificationsContext", 
    "VSBlockRegistrar", 
    "VehicleContextClient", 
    "absolute_import", 
    "arena_blocks", 
    "battle_hints_blocks", 
    "battle_hud_block", 
    "bitmask_blocks", 
    "camera_blocks", 
    "cgf_blocks", 
    "contexts", 
    "event_platform_blocks", 
    "g_blockRegistrar", 
    "game_settings_blocks", 
    "gameplay_logic_blocks", 
    "pet_system_blocks", 
    "platoon_blocks", 
    "player_blocks", 
    "pve_battle_hud_blocks", 
    "pve_common", 
    "registerContext", 
    "registerForClient", 
    "registerForGeneral", 
    "registerForUEEditor", 
    "registerForVSEditor", 
    "scene_blocks", 
    "sound_blocks", 
    "triggers_blocks", 
    "vehicle_blocks", 
    "vehicle_common", 
    "vehicle_mechanics_blocks", 
    "vehicle_mechanics_common"
  ]
}

### visual_script_client.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.AbilityContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "active", 
    "canActive", 
    "cleanup", 
    "cooldown", 
    "deploying", 
    "exhausted", 
    "getEquipmentName", 
    "interrupted", 
    "notrunning", 
    "onSetErrorState", 
    "preparing", 
    "ready", 
    "setCanActivate", 
    "setErrorKey", 
    "startupCooldown", 
    "unavailable"
  ], 
  "bases": [
    "visual_script_client.contexts.vehicle_context.VehicleContextClient"
  ]
}

### visual_script_client.AbilityContextClient.active

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.canActive

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.cleanup

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.cooldown

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.deploying

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.exhausted

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.getEquipmentName

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.interrupted

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.notrunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/contexts/ability_context.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.AbilityContextClient.onSetErrorState

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.preparing

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.ready

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.setCanActivate

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.setErrorKey

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.startupCooldown

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.AbilityContextClient.unavailable

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.EntityContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### visual_script_client.EntityContextClient.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.EntityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/contexts/entity_context.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.EntityContextClient.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.EntityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.SoundNotificationsContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "clearQueue", 
    "destroy", 
    "getCircumstanceIndex", 
    "getCircumstanceInfoBool", 
    "getCircumstanceInfoInt", 
    "getCircumstanceInfoString", 
    "getEventInfoBool", 
    "getEventInfoFloat", 
    "getEventInfoInt", 
    "getEventInfoString", 
    "getEventInfoStringArray", 
    "getFirstQueueEvent", 
    "getPlayingEventBoundVehicle", 
    "getPlayingEventIs2D", 
    "getPlayingEventName", 
    "getPlayingEventPosition", 
    "getPlayingEventVehicle", 
    "getSoundNotifications", 
    "log", 
    "onAddQueueEvent", 
    "onNotificationBegins", 
    "onPlayQueueEvent", 
    "playNextQueueEvent", 
    "replayLastQueueEvent", 
    "setCircumstanceGroupWeight", 
    "setCircumstanceWeight", 
    "setEventCooldown", 
    "setEventPriority"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### visual_script_client.SoundNotificationsContext.clearQueue

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/contexts/sound_notifications_context.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.SoundNotificationsContext.getCircumstanceIndex

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getCircumstanceInfoBool

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getCircumstanceInfoInt

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getCircumstanceInfoString

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getEventInfoBool

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getEventInfoFloat

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getEventInfoInt

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getEventInfoString

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getEventInfoStringArray

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getFirstQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getPlayingEventBoundVehicle

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getPlayingEventIs2D

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getPlayingEventName

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getPlayingEventPosition

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getPlayingEventVehicle

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.getSoundNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/contexts/sound_notifications_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.SoundNotificationsContext.log

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.onAddQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.onNotificationBegins

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.onPlayQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.playNextQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.replayLastQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.setCircumstanceGroupWeight

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.setCircumstanceWeight

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.setEventCooldown

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.SoundNotificationsContext.setEventPriority

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.SoundNotificationsContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.VSBlockRegistrar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aspects", 
    "getBlocks", 
    "getContexts", 
    "getEnums", 
    "getStructs", 
    "getTypes", 
    "regBlock", 
    "regBlocksFromModule", 
    "regContext", 
    "regType", 
    "regTypesFromModule"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.VSBlockRegistrar.aspects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.VSBlockRegistrar"
}

### visual_script_client.VSBlockRegistrar.getBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.getContexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.getEnums

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.getStructs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.regBlock

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.regBlocksFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.regContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.regType

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VSBlockRegistrar.regTypesFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VehicleContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### visual_script_client.VehicleContextClient.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VehicleContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/contexts/vehicle_context.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.VehicleContextClient.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.VehicleContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.g_blockRegistrar

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_domainBlocks", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainStructs", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_aspects", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_isEngineLoadContexts", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadBlocks", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadTypes", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_domainEnums", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainContexts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_domainTypes", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "visual_script.registrar.VSBlockRegistrar"
}

### visual_script_client.registerContext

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
    "filename": "scripts/client/visual_script_client/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.registerForClient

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
    "filename": "scripts/client/visual_script_client/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.registerForGeneral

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
    "filename": "scripts/client/visual_script_client/__init__.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.registerForUEEditor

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
    "filename": "scripts/client/visual_script_client/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.registerForVSEditor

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
    "filename": "scripts/client/visual_script_client/__init__.py", 
    "first_line": 92, 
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

- visual_script_client.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.active (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.canActive (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.cleanup (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.cooldown (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.deploying (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.exhausted (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.getEquipmentName (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.interrupted (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.notrunning (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.onSetErrorState (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.preparing (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.ready (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.setCanActivate (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.setErrorKey (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.startupCooldown (Runtime class dictionary)
- visual_script_client.AbilityContextClient — DECLARES_METHOD → visual_script_client.AbilityContextClient.unavailable (Runtime class dictionary)
- visual_script_client.AbilityContextClient — INHERITS → visual_script_client.contexts.vehicle_context.VehicleContextClient (Runtime class __bases__)
- visual_script_client.EntityContextClient — DECLARES_METHOD → visual_script_client.EntityContextClient.destroy (Runtime class dictionary)
- visual_script_client.EntityContextClient — DECLARES_METHOD → visual_script_client.EntityContextClient.getSelf (Runtime class dictionary)
- visual_script_client.EntityContextClient — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.clearQueue (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.destroy (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getCircumstanceIndex (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getCircumstanceInfoBool (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getCircumstanceInfoInt (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getCircumstanceInfoString (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getEventInfoBool (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getEventInfoFloat (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getEventInfoInt (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getEventInfoString (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getEventInfoStringArray (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getFirstQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getPlayingEventBoundVehicle (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getPlayingEventIs2D (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getPlayingEventName (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getPlayingEventPosition (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getPlayingEventVehicle (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.getSoundNotifications (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.log (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.onAddQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.onNotificationBegins (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.onPlayQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.playNextQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.replayLastQueueEvent (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.setCircumstanceGroupWeight (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.setCircumstanceWeight (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.setEventCooldown (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.SoundNotificationsContext.setEventPriority (Runtime class dictionary)
- visual_script_client.SoundNotificationsContext — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.getContexts (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.getEnums (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.getStructs (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.getTypes (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.regBlock (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.regContext (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.regType (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_METHOD → visual_script_client.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- visual_script_client.VSBlockRegistrar — DECLARES_PROPERTY → visual_script_client.VSBlockRegistrar.aspects (Runtime property descriptor)
- visual_script_client.VSBlockRegistrar — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.VehicleContextClient — DECLARES_METHOD → visual_script_client.VehicleContextClient.destroy (Runtime class dictionary)
- visual_script_client.VehicleContextClient — DECLARES_METHOD → visual_script_client.VehicleContextClient.getSelf (Runtime class dictionary)
- visual_script_client.VehicleContextClient — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client — EXPOSES_RUNTIME_INSTANCE → visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- visual_script_client — IMPORTS → visual_script_client.arena_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.battle_hints_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.battle_hud_block (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.bitmask_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.camera_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.cgf_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.contexts (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.event_platform_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.game_settings_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.gameplay_logic_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.pet_system_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.platoon_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.player_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.pve_battle_hud_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.pve_common (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.scene_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.sound_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.triggers_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.vehicle_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.vehicle_common (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.vehicle_mechanics_blocks (Runtime module namespace reference)
- visual_script_client — IMPORTS → visual_script_client.vehicle_mechanics_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:07Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 88 relationships.
