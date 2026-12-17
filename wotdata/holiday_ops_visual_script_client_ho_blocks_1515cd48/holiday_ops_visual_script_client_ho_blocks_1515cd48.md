# holiday_ops.visual_script_client.ho_blocks runtime API

- Module: holiday_ops.visual_script_client.ho_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:50Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### holiday_ops.visual_script_client.ho_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "CGF", 
    "ClientUpdateManager", 
    "CreateCollider", 
    "CurrentVehicle", 
    "EDITOR_TYPE", 
    "FadeIn", 
    "FadeOut", 
    "GenericComponents", 
    "GetAnimatorState", 
    "GetCurrentObject", 
    "GetDogTokenReceived", 
    "GetEnvironmentState", 
    "GetNavigation", 
    "GetSackOwnerTokenReceived", 
    "GetSlotInfo", 
    "GiftMachineButtonPress", 
    "HandleKeyEvent", 
    "HidePreviewUI", 
    "InputHandler", 
    "IsChallengeMainQuestsCompleted", 
    "IsChallengeUpdated", 
    "IsEventSuspended", 
    "IsFriendHangar", 
    "IsGuestQuestsCompletedFully", 
    "IsPreviewVehicleOrStyleSelected", 
    "IsTokenReceived", 
    "Meta", 
    "NYSwitchCamera", 
    "NavigateTo", 
    "NewYearMeta", 
    "NyCoinsCount", 
    "OnBoughtToy", 
    "OnCelebQuestReroll", 
    "OnChallengeUpdated", 
    "OnCloseCelebrityStories", 
    "OnCustomizationObjectLevelUp", 
    "OnDogTokenReceived", 
    "OnEnvironmentStateUpdated", 
    "OnEventStateUpdate", 
    "OnExitPreview", 
    "OnFriendHangarSwitched", 
    "OnGiftMachineRedButtonPressStateChange", 
    "OnGuestDoAction", 
    "OnGuestTokenReceived", 
    "OnHangToy", 
    "OnMegaTokenReceived", 
    "OnNavigation", 
    "OnNyCoinsCountChange", 
    "OnPreviewVehicleOrStyleSelected", 
    "OnResourcesUpdate", 
    "OnRewardAnimationChange", 
    "OnSackOwnerTokenReceived", 
    "OnVehicleChanged", 
    "Physics", 
    "SLOT_TYPE", 
    "SendObjectHoverEvent", 
    "ShowCelebrityStory", 
    "ShowPreviewUI", 
    "ShowSimpleTooltip", 
    "SwitchEnvironmentState", 
    "_MEGA_DECORATION_TOKEN_BY_CAMERANAME", 
    "absolute_import", 
    "app_loader", 
    "camera_blocks", 
    "celebrity_quests_helpers", 
    "commonConstants", 
    "dependency", 
    "dependencyImporter", 
    "event_dispatcher", 
    "events", 
    "gameControlSkeletons", 
    "game_control", 
    "guiConstants", 
    "guiShared", 
    "guiSharedUtils", 
    "hangar_camera_manager", 
    "hoGuiShared", 
    "ho_loggers", 
    "navigation", 
    "settings_constants", 
    "wg_async", 
    "wulf"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.ASPECT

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

### holiday_ops.visual_script_client.ho_blocks.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "editorType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.CreateCollider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.CreateCollider._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.CreateCollider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.FadeIn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FadeIn__fadeManager", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.FadeIn._execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.FadeIn", 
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

### holiday_ops.visual_script_client.ho_blocks.FadeOut

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FadeOut__fadeManager", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.FadeOut._execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.FadeOut", 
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

### holiday_ops.visual_script_client.ho_blocks.GetAnimatorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.GetAnimatorState._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetAnimatorState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.GetCurrentObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.GetCurrentObject._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetCurrentObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GetDogTokenReceived__hoController", 
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived._exec

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GetEnvironmentState__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.GetNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.GetNavigation._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GetSackOwnerTokenReceived__hoController", 
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived._exec

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.GetSlotInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GetSlotInfo__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.GetSlotInfo._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetSlotInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GiftMachineButtonPress__giftMachineCtrl", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_handleKeyEvent", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent._handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.HidePreviewUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.HidePreviewUI._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HidePreviewUI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_IsChallengeMainQuestsCompleted__celebritySceneController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_IsChallengeUpdated__celebritySceneController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.IsEventSuspended

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_IsEventSuspended__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.IsEventSuspended._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsEventSuspended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.IsFriendHangar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_IsFriendHangar__friendsService", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.IsFriendHangar._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsFriendHangar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_IsGuestQuestsCompletedFully__celebrityController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.IsTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_IsTokenReceived__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.IsTokenReceived._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta", 
    "visual_script_client.camera_blocks.SwitchCamera"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.NavigateTo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_NavigateTo__friendsService", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.NavigateTo._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NavigateTo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.NyCoinsCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_NyCoinsCount__hoController", 
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.NyCoinsCount._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NyCoinsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnBoughtToy__hoController", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnCelebQuestReroll__celebrityController", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnChallengeUpdated__celebritySceneController", 
    "_onQuestsUpdated", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated._onQuestsUpdated

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories._execute

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnCustomizationObjectLevelUp__hoController", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OnDogTokenReceived__friendsService", 
    "_OnDogTokenReceived__hoController", 
    "_OnDogTokenReceived__onTokensUpdate", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._OnDogTokenReceived__onTokensUpdate

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._exec

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnEnvironmentStateUpdated__hoController", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnEventStateUpdate__hoController", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview._execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnFriendHangarSwitched__friendsService", 
    "_execute", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched._execute

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnGiftMachineRedButtonPressStateChange__giftMachineCtrl", 
    "_OnGiftMachineRedButtonPressStateChange__onRedButtonStateChanged", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._OnGiftMachineRedButtonPressStateChange__onRedButtonStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnGuestDoAction__celebrityController", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction._exec

- Kind: method
- Signature: (self, guestName, actionType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "guestName", 
      "actionType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnGuestTokenReceived__celebrityController", 
    "_OnGuestTokenReceived__friendsService", 
    "_OnGuestTokenReceived__hoController", 
    "_exec", 
    "_handleTokenUpdate", 
    "_initialize", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._exec

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._handleTokenUpdate

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._initialize

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnHangToy__hoController", 
    "_execute", 
    "_executeList", 
    "onFinishScript", 
    "onStartScript", 
    "subscribeUpdateSlots", 
    "unsubscribeUpdateSlots"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy._execute

- Kind: method
- Signature: (self, slotID, toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy._executeList

- Kind: method
- Signature: (self, slotsInfoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsInfoList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.subscribeUpdateSlots

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.unsubscribeUpdateSlots

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnMegaTokenReceived__execForToken", 
    "_OnMegaTokenReceived__finalizeGlade", 
    "_OnMegaTokenReceived__friendsService", 
    "_OnMegaTokenReceived__hangarSpace", 
    "_OnMegaTokenReceived__hoController", 
    "_OnMegaTokenReceived__onTokensUpdate", 
    "_init", 
    "_onCameraSwitched", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__execForToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__finalizeGlade

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__onTokensUpdate

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._init

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._onCameraSwitched

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onObjectStateChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnNavigation._onObjectStateChanged

- Kind: method
- Signature: (self, objectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnNavigation.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnNavigation.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnNyCoinsCountChange__hoController", 
    "_OnNyCoinsCountChange__onHOCoinsUpdate", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._OnNyCoinsCountChange__onHOCoinsUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_OnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected._OnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnResourcesUpdate__hoController", 
    "_handleUpdate", 
    "_initialize", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._handleUpdate

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._initialize

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnRewardAnimationChange__giftMachineCtrl", 
    "_OnRewardAnimationChange__onSkipAnimStateChanged", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._OnRewardAnimationChange__onSkipAnimStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OnSackOwnerTokenReceived__friendsService", 
    "_OnSackOwnerTokenReceived__hoController", 
    "_OnSackOwnerTokenReceived__onTokensUpdate", 
    "_exec", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._OnSackOwnerTokenReceived__onTokensUpdate

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._exec

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OnVehicleChanged__hangarSpace", 
    "_OnVehicleChanged__onVehicleChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged._OnVehicleChanged__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.SLOT_TYPE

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

### holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HOVER_IN", 
    "HOVER_OUT", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ShowSimpleTooltip__appLoader", 
    "_onHideSimpleTooltip", 
    "_onShowSimpleTooltip"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onHideSimpleTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onShowSimpleTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_SwitchEnvironmentState__hoController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
  ]
}

### holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/visual_script_client/ho_blocks.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.visual_script_client.ho_blocks._MEGA_DECORATION_TOKEN_BY_CAMERANAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### holiday_ops.visual_script_client.ho_blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dependency.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.visual_script_client.ho_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block._getInitParams (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block._getSlots (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block._writeLog (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.blockId (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.captionText (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.planName (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.validate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Block.validateAllRequired (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.CreateCollider — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.CreateCollider._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.CreateCollider — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.CreateCollider — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.FadeIn — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.FadeIn._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.FadeIn — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.FadeIn — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.FadeOut — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.FadeOut._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.FadeOut — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.FadeOut — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetAnimatorState — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.GetAnimatorState._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetAnimatorState — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetAnimatorState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetCurrentObject — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.GetCurrentObject._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetCurrentObject — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetCurrentObject — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetNavigation — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.GetNavigation._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetNavigation — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetNavigation — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetSlotInfo — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.GetSlotInfo._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GetSlotInfo — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GetSlotInfo — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent._handleKeyEvent (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HidePreviewUI — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.HidePreviewUI._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.HidePreviewUI — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.HidePreviewUI — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsEventSuspended — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.IsEventSuspended._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsEventSuspended — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsEventSuspended — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsFriendHangar — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.IsFriendHangar._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsFriendHangar — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsFriendHangar — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.IsTokenReceived._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.IsTokenReceived — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.IsTokenReceived — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.Meta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Meta.blockAspects (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Meta.blockCategory (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Meta.blockColor (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Meta.blockIcon (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Meta.blockModule (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Meta.blockName (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Meta.initParams (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.Meta.mode (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera — INHERITS → visual_script_client.camera_blocks.SwitchCamera (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NavigateTo — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.NavigateTo._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NavigateTo — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NavigateTo — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockAspects (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockCategory (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockColor (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockIcon (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NewYearMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NyCoinsCount — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.NyCoinsCount._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.NyCoinsCount — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.NyCoinsCount — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnBoughtToy._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnBoughtToy — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated._onQuestsUpdated (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._OnDogTokenReceived__onTokensUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnExitPreview._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnExitPreview — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._OnGiftMachineRedButtonPressStateChange__onRedButtonStateChanged (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._handleTokenUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._initialize (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnHangToy._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnHangToy._executeList (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnHangToy.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnHangToy.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnHangToy.subscribeUpdateSlots (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnHangToy.unsubscribeUpdateSlots (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnHangToy — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__execForToken (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__finalizeGlade (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__onTokensUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._init (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._onCameraSwitched (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnNavigation._onObjectStateChanged (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnNavigation.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnNavigation.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnNavigation — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._OnNyCoinsCountChange__onHOCoinsUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected._OnPreviewVehicleOrStyleSelected__onPreviewVehicleSelected (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._handleUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._initialize (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._OnRewardAnimationChange__onSkipAnimStateChanged (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._OnSackOwnerTokenReceived__onTokensUpdate (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._exec (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged._OnVehicleChanged__onVehicleChanged (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onFinishScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onStartScript (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onHideSimpleTooltip (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onShowSimpleTooltip (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState — DECLARES_METHOD → holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState._execute (Runtime class dictionary)
- holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState — INHERITS → holiday_ops.visual_script_client.ho_blocks.NewYearMeta (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → CGF (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → CurrentVehicle (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → GenericComponents (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → Physics (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → cgf_components.hangar_camera_manager (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → frameworks.wulf (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → gui.ClientUpdateManager (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → gui.InputHandler (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → gui.shared (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops.gui.ho_constants (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops.gui.shared (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops.gui.shared.event_dispatcher (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops.gui.shared.events (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops.helpers.celebrity_quests_helpers (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops.helpers.navigation (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops.skeletons.game_control (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops.ui_logging.loggers (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → holiday_ops_common.ho_constants (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → skeletons.gui.app_loader (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → skeletons.gui.game_control (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → skeletons.gui.shared.utils (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → visual_script_client.camera_blocks (Runtime module namespace reference)
- holiday_ops.visual_script_client.ho_blocks — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:50Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 271 relationships.
