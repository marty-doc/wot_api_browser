# notification.NotificationPopUpViewer runtime API

- Module: notification.NotificationPopUpViewer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:42Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### notification.NotificationPopUpViewer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseNotificationView", 
    "IConnectionManager", 
    "IHangarSpace", 
    "Milestones", 
    "NOTIFICATION_STATE", 
    "NotificationGroup", 
    "NotificationMVC", 
    "NotificationPopUpViewer", 
    "NotificationPopUpViewerMeta", 
    "NotificationPriorityLevel", 
    "TYPE_CHECKING", 
    "TimeFormatter", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "dynamicNotificationRegister", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_settings", 
    "logging"
  ]
}

### notification.NotificationPopUpViewer.BaseNotificationView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFlashID", 
    "_getNotificationID", 
    "cleanUp", 
    "setModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationPopUpViewer.BaseNotificationView._getFlashID

- Kind: method
- Signature: (self, notificationInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.BaseNotificationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificationInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseNotificationView.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.BaseNotificationView._getNotificationID

- Kind: method
- Signature: (self, flashId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.BaseNotificationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseNotificationView.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.BaseNotificationView.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.BaseNotificationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseNotificationView.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.BaseNotificationView.setModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.BaseNotificationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseNotificationView.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationPopUpViewer.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

### notification.NotificationPopUpViewer.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationPopUpViewer.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

### notification.NotificationPopUpViewer.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### notification.NotificationPopUpViewer.NOTIFICATION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LIST", 
    "POPUPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationPopUpViewer.NotificationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_NotificationPopUpViewer__allAlertsMessageCloseHandler", 
    "_NotificationPopUpViewer__connectionMgr", 
    "_NotificationPopUpViewer__displayStateChangeHandler", 
    "_NotificationPopUpViewer__getPopUpVO", 
    "_NotificationPopUpViewer__hangarSpace", 
    "_NotificationPopUpViewer__incrementOrDecrementNotifiedMessagesCount", 
    "_NotificationPopUpViewer__isLocked", 
    "_NotificationPopUpViewer__onLockPopUpMessages", 
    "_NotificationPopUpViewer__onNotificationReceived", 
    "_NotificationPopUpViewer__onNotificationRemoved", 
    "_NotificationPopUpViewer__onNotificationUpdated", 
    "_NotificationPopUpViewer__onPopUpPaddingChanged", 
    "_NotificationPopUpViewer__onUnlockPopUpMessages", 
    "_NotificationPopUpViewer__sendMessageForDisplay", 
    "_NotificationPopUpViewer__showAlertMessage", 
    "_NotificationPopUpViewer__showMessagesFromQueue", 
    "_NotificationPopUpViewer__startNotifications", 
    "_dispose", 
    "_getSettings", 
    "_onLoadingMilestoneReached", 
    "_populate", 
    "getMessageActualTime", 
    "onClickAction", 
    "onMessageHidden", 
    "registerGFNotification", 
    "setListClear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.NotificationPopUpViewerMeta.NotificationPopUpViewerMeta", 
    "notification.BaseNotificationView.BaseNotificationView"
  ]
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__allAlertsMessageCloseHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__displayStateChangeHandler

- Kind: method
- Signature: (self, oldState, newState, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "oldState", 
      "newState", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__getPopUpVO

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__incrementOrDecrementNotifiedMessagesCount

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__isLocked

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onLockPopUpMessages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "lockHigh", 
      "useQueue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationReceived

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationRemoved

- Kind: method
- Signature: (self, typeID, entityID, groupID, countOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID", 
      "groupID", 
      "countOnce"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationUpdated

- Kind: method
- Signature: (self, notification, isStateChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notification", 
      "isStateChanged"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onPopUpPaddingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enabled", 
      "paddinX", 
      "paddinY"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onUnlockPopUpMessages

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__sendMessageForDisplay

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__showAlertMessage

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__showMessagesFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__startNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._onLoadingMilestoneReached

- Kind: method
- Signature: (self, milestoneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "milestoneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer.getMessageActualTime

- Kind: method
- Signature: (self, msTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer.onClickAction

- Kind: method
- Signature: (self, typeID, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer.onMessageHidden

- Kind: method
- Signature: (self, byTimeout, wasNotified, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "byTimeout", 
      "wasNotified", 
      "typeID", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer.registerGFNotification

- Kind: method
- Signature: (self, component, alias, gfViewName, isPopUp, linkageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "component", 
      "alias", 
      "gfViewName", 
      "isPopUp", 
      "linkageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewer.setListClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationPopUpViewer.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_appendMessageS", 
    "as_hasPopUpIndexS", 
    "as_initInfoS", 
    "as_removeAllMessagesS", 
    "as_removeMessageS", 
    "as_setViewPaddingS", 
    "as_updateMessageS", 
    "getMessageActualTime", 
    "onClickAction", 
    "onMessageHidden", 
    "registerGFNotification", 
    "setListClear"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_appendMessageS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_hasPopUpIndexS

- Kind: method
- Signature: (self, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_initInfoS

- Kind: method
- Signature: (self, maxMessagessCount, padding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "maxMessagessCount", 
      "padding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_removeAllMessagesS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_removeMessageS

- Kind: method
- Signature: (self, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_setViewPaddingS

- Kind: method
- Signature: (self, enabled, paddingX, paddingY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enabled", 
      "paddingX", 
      "paddingY"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_updateMessageS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.getMessageActualTime

- Kind: method
- Signature: (self, msTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.onClickAction

- Kind: method
- Signature: (self, typeID, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.onMessageHidden

- Kind: method
- Signature: (self, byTimeout, wasNotified, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "byTimeout", 
      "wasNotified", 
      "typeID", 
      "entityID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.registerGFNotification

- Kind: method
- Signature: (self, component, alias, gfViewName, isPopUp, linkageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "component", 
      "alias", 
      "gfViewName", 
      "isPopUp", 
      "linkageData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.setListClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/NotificationPopUpViewerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationPopUpViewer.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### notification.NotificationPopUpViewer.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationPopUpViewer.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### notification.NotificationPopUpViewer.dynamicNotificationRegister

- Kind: function
- Signature: (owner, component, alias, gfViewName, isPopUp, linkageData, onDone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "owner", 
      "component", 
      "alias", 
      "gfViewName", 
      "isPopUp", 
      "linkageData", 
      "onDone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/utils.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationPopUpViewer.g_playerEvents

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- notification.NotificationPopUpViewer.BaseNotificationView — DECLARES_METHOD → notification.NotificationPopUpViewer.BaseNotificationView._getFlashID (Runtime class dictionary)
- notification.NotificationPopUpViewer.BaseNotificationView — DECLARES_METHOD → notification.NotificationPopUpViewer.BaseNotificationView._getNotificationID (Runtime class dictionary)
- notification.NotificationPopUpViewer.BaseNotificationView — DECLARES_METHOD → notification.NotificationPopUpViewer.BaseNotificationView.cleanUp (Runtime class dictionary)
- notification.NotificationPopUpViewer.BaseNotificationView — DECLARES_METHOD → notification.NotificationPopUpViewer.BaseNotificationView.setModel (Runtime class dictionary)
- notification.NotificationPopUpViewer.BaseNotificationView — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.disconnect (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.initiateConnection (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.isConnected (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.isDisconnected (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.isStandalone (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.setLastLogin (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_METHOD → notification.NotificationPopUpViewer.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.areaID (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.availableHosts (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.connectionMethod (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.databaseID (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.lastLoginName (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.loginName (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.peripheryID (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.serverUserName (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IConnectionManager.url (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.destroy (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.getAnchorParams (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.init (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.refreshSpace (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.removeVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.spaceLoading (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.updateVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_METHOD → notification.NotificationPopUpViewer.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.inited (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.isModelLoaded (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.isPremium (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.space (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.spaceID (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.spaceInited (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.spacePath (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.videoCameraController (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — DECLARES_PROPERTY → notification.NotificationPopUpViewer.IHangarSpace.visibilityMask (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- notification.NotificationPopUpViewer.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- notification.NotificationPopUpViewer.NOTIFICATION_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_appendMessageS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_hasPopUpIndexS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_initInfoS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_removeAllMessagesS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_removeMessageS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_setViewPaddingS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_updateMessageS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.getMessageActualTime (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.onClickAction (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.onMessageHidden (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.registerGFNotification (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.setListClear (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__allAlertsMessageCloseHandler (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__displayStateChangeHandler (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__getPopUpVO (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__incrementOrDecrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__isLocked (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onLockPopUpMessages (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationReceived (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationRemoved (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationUpdated (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onPopUpPaddingChanged (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onUnlockPopUpMessages (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__sendMessageForDisplay (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__showAlertMessage (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__showMessagesFromQueue (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__startNotifications (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._dispose (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._getSettings (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._onLoadingMilestoneReached (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer._populate (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer.getMessageActualTime (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer.onClickAction (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer.onMessageHidden (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer.registerGFNotification (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPopUpViewer.setListClear (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — INHERITS → gui.Scaleform.daapi.view.meta.NotificationPopUpViewerMeta.NotificationPopUpViewerMeta (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPopUpViewer — INHERITS → notification.BaseNotificationView.BaseNotificationView (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPriorityLevel — DECLARES_METHOD → notification.NotificationPopUpViewer.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — DECLARES_METHOD → notification.NotificationPopUpViewer.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- notification.NotificationPopUpViewer — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- notification.NotificationPopUpViewer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- notification.NotificationPopUpViewer — IMPORTS → logging (Runtime module namespace reference)
- notification.NotificationPopUpViewer — IMPORTS → notification.NotificationMVC (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:42Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 123 relationships.
