# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/user_missions/user_missions_hub_content_inject.py
- Source type: loose
- Package: 
- SHA-1: 45e53f157817c90a2a8accc157b4ecca72faabb1
- Status: **SOURCE_PARSED**
- Module: user_missions_hub_content_inject

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- UserMissionsHubContentInject — class (line 6)
  - Bases: InjectComponentAdaptor; UserMissionsHubContentInjectMeta
- UserMissionsHubContentInject.__init__ — method (line 8)
  - Arguments: self; tabID; questId; challengeId
- UserMissionsHubContentInject._makeInjectView — method (line 14)
  - Arguments: self

## Imports and inheritance

- user_missions_hub_content_inject -> __future__ (IMPORTS, line 2)
- user_missions_hub_content_inject -> gui.Scaleform.daapi.view.meta.UserMissionsHubContentInjectMeta (IMPORTS, line 3)
- user_missions_hub_content_inject -> gui.Scaleform.framework.entities.inject_component_adaptor (IMPORTS, line 4)
- user_missions_hub_content_inject.UserMissionsHubContentInject -> InjectComponentAdaptor (INHERITS, line 6)
- user_missions_hub_content_inject.UserMissionsHubContentInject -> UserMissionsHubContentInjectMeta (INHERITS, line 6)
- user_missions_hub_content_inject -> gui.impl.lobby.user_missions.hub.hub_view (IMPORTS, line 15)

## Function and method calls

- UserMissionsHubContentInject.__init__ -> super().__init__ (line 9)
- UserMissionsHubContentInject.__init__ -> super (line 9)
- UserMissionsHubContentInject._makeInjectView -> HubView (line 16)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self.tabID [STORE] (line 10)
- self.questId [STORE] (line 11)
- self.challengeId [STORE] (line 12)
- self.tabID [LOAD] (line 16)
- self.questId [LOAD] (line 16)
- self.challengeId [LOAD] (line 16)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in UserMissionsHubContentInject.__init__ (line 10)
- ATTRIBUTE_ASSIGNMENT in UserMissionsHubContentInject.__init__ (line 11)
- ATTRIBUTE_ASSIGNMENT in UserMissionsHubContentInject.__init__ (line 12)
- RETURN in UserMissionsHubContentInject._makeInjectView (line 16)

## Name references

- super in UserMissionsHubContentInject.__init__ (line 9)
- UserMissionsHubContentInject in UserMissionsHubContentInject.__init__ (line 9)
- self in UserMissionsHubContentInject.__init__ (line 9)
- self in UserMissionsHubContentInject.__init__ (line 10)
- tabID in UserMissionsHubContentInject.__init__ (line 10)
- self in UserMissionsHubContentInject.__init__ (line 11)
- questId in UserMissionsHubContentInject.__init__ (line 11)
- self in UserMissionsHubContentInject.__init__ (line 12)
- challengeId in UserMissionsHubContentInject.__init__ (line 12)
- HubView in UserMissionsHubContentInject._makeInjectView (line 16)
- self in UserMissionsHubContentInject._makeInjectView (line 16)
- self in UserMissionsHubContentInject._makeInjectView (line 16)
- self in UserMissionsHubContentInject._makeInjectView (line 16)
