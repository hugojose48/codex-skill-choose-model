## Delegation authorization

The user explicitly authorizes the choose-model skill to delegate
tasks automatically when beneficial, without requesting additional
confirmation for each invocation, subject to host permissions.

This authorization applies to tasks routed through the choose-model
skill within the scope of this project.

The skill must:
- Respect host permissions and execution restrictions.
- Verify model availability before delegation.
- Avoid unnecessary delegation and context duplication.
- Preserve existing permissions for external side effects.
- Prevent recursive delegation.
- Validate delegated results before delivery.
- Never authorize additional paid services or purchases.
- Never expand the original scope of the user's request.
- Respect explicit user instructions that restrict delegation.
