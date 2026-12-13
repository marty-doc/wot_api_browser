# holiday_ops.visual_script_client.ho_blocks runtime API

- Module: holiday_ops.visual_script_client.ho_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:26Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### holiday_ops.visual_script_client.ho_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 90, 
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
  "attribute_count": 8, 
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
  "attribute_count": 19, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Block"
}

### holiday_ops.visual_script_client.ho_blocks.CreateCollider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.CreateCollider"
}

### holiday_ops.visual_script_client.ho_blocks.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.FadeIn"
}

### holiday_ops.visual_script_client.ho_blocks.FadeOut

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.FadeOut"
}

### holiday_ops.visual_script_client.ho_blocks.GetAnimatorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetAnimatorState"
}

### holiday_ops.visual_script_client.ho_blocks.GetCurrentObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetCurrentObject"
}

### holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetDogTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetEnvironmentState"
}

### holiday_ops.visual_script_client.ho_blocks.GetNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetNavigation"
}

### holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetSackOwnerTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.GetSlotInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GetSlotInfo"
}

### holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.GiftMachineButtonPress"
}

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent"
}

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent"
}

### holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HandleKeyEvent"
}

### holiday_ops.visual_script_client.ho_blocks.HidePreviewUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.HidePreviewUI"
}

### holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsChallengeMainQuestsCompleted"
}

### holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsChallengeUpdated"
}

### holiday_ops.visual_script_client.ho_blocks.IsEventSuspended

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsEventSuspended"
}

### holiday_ops.visual_script_client.ho_blocks.IsFriendHangar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsFriendHangar"
}

### holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsGuestQuestsCompletedFully"
}

### holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsPreviewVehicleOrStyleSelected"
}

### holiday_ops.visual_script_client.ho_blocks.IsTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.IsTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

### holiday_ops.visual_script_client.ho_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

### holiday_ops.visual_script_client.ho_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

### holiday_ops.visual_script_client.ho_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.Meta"
}

### holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NYSwitchCamera"
}

### holiday_ops.visual_script_client.ho_blocks.NavigateTo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NavigateTo"
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
}

### holiday_ops.visual_script_client.ho_blocks.NewYearMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NewYearMeta"
}

### holiday_ops.visual_script_client.ho_blocks.NyCoinsCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.NyCoinsCount"
}

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnBoughtToy.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnBoughtToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll"
}

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll"
}

### holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCelebQuestReroll"
}

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated"
}

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated"
}

### holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnChallengeUpdated"
}

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories"
}

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories"
}

### holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCloseCelebrityStories"
}

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp"
}

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp"
}

### holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnCustomizationObjectLevelUp"
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived._exec

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnDogTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated"
}

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated"
}

### holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEnvironmentStateUpdated"
}

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate"
}

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate"
}

### holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnEventStateUpdate"
}

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview"
}

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview"
}

### holiday_ops.visual_script_client.ho_blocks.OnExitPreview.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnExitPreview"
}

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched"
}

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched"
}

### holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnFriendHangarSwitched"
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGiftMachineRedButtonPressStateChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction"
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction"
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestDoAction"
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._handleTokenUpdate

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived._initialize

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnGuestTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy._executeList

- Kind: method
- Signature: (self, slotsInfoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.subscribeUpdateSlots

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnHangToy.unsubscribeUpdateSlots

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnHangToy"
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__finalizeGlade

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._OnMegaTokenReceived__onTokensUpdate

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._init

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived._onCameraSwitched

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnMegaTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation"
}

### holiday_ops.visual_script_client.ho_blocks.OnNavigation.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation"
}

### holiday_ops.visual_script_client.ho_blocks.OnNavigation.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNavigation"
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnNyCoinsCountChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected"
}

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected"
}

### holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnPreviewVehicleOrStyleSelected"
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate"
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate._initialize

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate"
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate"
}

### holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnResourcesUpdate"
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange._exec

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnRewardAnimationChange"
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived._exec

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnSackOwnerTokenReceived"
}

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged"
}

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged"
}

### holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.OnVehicleChanged"
}

### holiday_ops.visual_script_client.ho_blocks.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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
  "attribute_count": 6, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.SendObjectHoverEvent"
}

### holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowCelebrityStory"
}

### holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowPreviewUI"
}

### holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip"
}

### holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip._onShowSimpleTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.ShowSimpleTooltip"
}

### holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "holiday_ops.visual_script_client.ho_blocks.SwitchEnvironmentState"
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
  "callable": true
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

- 2026-12-13T12:32:26Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 271 relationships.
