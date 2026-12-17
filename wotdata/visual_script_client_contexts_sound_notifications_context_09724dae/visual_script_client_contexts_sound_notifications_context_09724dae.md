# visual_script_client.contexts.sound_notifications_context runtime API

- Module: visual_script_client.contexts.sound_notifications_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:10Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### visual_script_client.contexts.sound_notifications_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "SLOT_TYPE", 
    "SoundNotificationsContext", 
    "VScriptContext", 
    "absolute_import", 
    "arrayOf", 
    "vse_event_out", 
    "vse_func_call", 
    "weakref"
  ]
}

### visual_script_client.contexts.sound_notifications_context.ASPECT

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

### visual_script_client.contexts.sound_notifications_context.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext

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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.clearQueue

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getCircumstanceIndex

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getCircumstanceInfoBool

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getCircumstanceInfoInt

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getCircumstanceInfoString

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoBool

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoFloat

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoInt

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoString

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoStringArray

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getFirstQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventBoundVehicle

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventIs2D

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventName

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventPosition

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventVehicle

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getSoundNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.log

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.onAddQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.onNotificationBegins

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.onPlayQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.playNextQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.replayLastQueueEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.setCircumstanceGroupWeight

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.setCircumstanceWeight

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.setEventCooldown

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.setEventPriority

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext", 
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

### visual_script_client.contexts.sound_notifications_context.VScriptContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.contexts.sound_notifications_context.VScriptContext._is_sub_class_of

- Kind: method
- Signature: (cls, cls_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.VScriptContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cls_name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.contexts.sound_notifications_context.VScriptContext._vse_aspect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.contexts.sound_notifications_context.VScriptContext"
}

### visual_script_client.contexts.sound_notifications_context.VScriptContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.VScriptContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.contexts.sound_notifications_context.VScriptContext.triggerEvent

- Kind: method
- Signature: (self, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.sound_notifications_context.VScriptContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.contexts.sound_notifications_context.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/slot_types.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.contexts.sound_notifications_context.vse_event_out

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script_client.contexts.sound_notifications_context.vse_func_call

- Kind: function
- Signature: (res, args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "res", 
      "args"
    ], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script_client.contexts.sound_notifications_context.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.sound_notifications_context.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.clearQueue (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.destroy (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getCircumstanceIndex (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getCircumstanceInfoBool (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getCircumstanceInfoInt (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getCircumstanceInfoString (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoBool (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoFloat (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoInt (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoString (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getEventInfoStringArray (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getFirstQueueEvent (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventBoundVehicle (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventIs2D (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventName (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventPosition (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getPlayingEventVehicle (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.getSoundNotifications (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.log (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.onAddQueueEvent (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.onNotificationBegins (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.onPlayQueueEvent (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.playNextQueueEvent (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.replayLastQueueEvent (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.setCircumstanceGroupWeight (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.setCircumstanceWeight (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.setEventCooldown (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext.setEventPriority (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.SoundNotificationsContext — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client.contexts.sound_notifications_context.VScriptContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.VScriptContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.VScriptContext.destroy (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.VScriptContext — DECLARES_METHOD → visual_script_client.contexts.sound_notifications_context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script_client.contexts.sound_notifications_context.VScriptContext — DECLARES_PROPERTY → visual_script_client.contexts.sound_notifications_context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script_client.contexts.sound_notifications_context.VScriptContext — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.sound_notifications_context — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.contexts.sound_notifications_context — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:10Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 38 relationships.
