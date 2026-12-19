# Beta Admin Audit Logs Endpoints

(beta) Admin API - access audit logs. Requires an admin API key.

### Examples

Real world code examples

_Get Audit Logs_

**GET** /v1/admin/audit-logs

---

List audit log entries for the Organization.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### actor\_type

array<"HUMAN"|"API\_KEY"|"ADMIN\_API\_KEY"|"SERVICE\_ACCOUNT"|"OTHER"\>|null

Actor types to include in the audit log results.

##### event\_type

array<"user.create"|"user.delete"|"user.log\_in"|"user.info.update"|"user.password.update"|"user.phone\_number.verify"|"user.organization.leave"|"user.organization.role.update"|"user.organization.delete"|"user.organization.join"|"organization.create"|"organization.delete"|"organization.update"|"organization.invite.send"|"organization.invite.resend"|"organization.invite.accepted"|"organization.invite.revoked"|"organization.join\_by\_email\_domain"|"organization.domain\_verification.disable"|"organization.domain\_verification.enable"|"organization.email\_domain\_authentication.enable"|"organization.email\_domain\_authentication.disable"|"organization.saml\_authentication.enable"|"organization.saml\_authentication.disable"|"organization.saml\_authentication.sso\_user\_provisioning.update"|"organization.scim\_sync.trigger"|"organization.scim.secret.rotate"|"organization.seat\_auto\_assign.enable"|"organization.seat\_auto\_assign.disable"|"organization.kind.update"|"organization.sso\_seat\_auto\_assign.enable"|"organization.sso\_seat\_auto\_assign.disable"|"workspace.create"|"workspace.update"|"workspace.delete"|"workspace.member.add"|"workspace.member.remove"|"workspace.member.role.update"|"user\_group.create"|"user\_group.update"|"user\_group.delete"|"user\_group.member.add"|"user\_group.member.remove"|"user\_group.workspace.provision"|"user\_group.workspace.deprovision"|"user\_group.workspace.update"|"billing.information.updated"|"billing.payment\_method.added"|"billing.payment\_method.removed"|"billing.payment\_method.default\_changed"|"billing.invoice.retried"|"billing.subscription.subscribe"|"billing.subscription.unsubscribe"|"billing.subscription.cancel\_unsubscribe"|"billing.subscription.add\_seats"|"billing.subscription.remove\_seats"|"billing.subscription.termination\_date.updated"|"billing.credits.added"|"billing.gift\_code.used"|"billing.credit\_coupon.used"|"billing.subscription\_coupon.used"|"billing.monthly\_limit.updated"|"billing.workspace\_monthly\_limit.updated"|"billing.shared\_budget\_override.updated"|"billing.auto\_recharge.updated"|"billing.seat.grant"|"billing.seat.revoke"|"billing.priority\_service\_tier.updated"|"billing.priority\_service\_tier.removed"|"le\_chat.conversation.created"|"le\_chat.temporary\_conversation.created"|"le\_chat.temporary\_conversation.converted"|"le\_chat.conversation.deleted"|"le\_chat.conversation\_batch.deleted"|"le\_chat.conversation.public\_sharing.enabled"|"le\_chat.conversation.public\_sharing.disabled"|"le\_chat.flash\_answers.enabled"|"le\_chat.flash\_answers.disabled"|"le\_chat.localisation\_sharing.enabled"|"le\_chat.localisation\_sharing.disabled"|"le\_chat.memories.enabled"|"le\_chat.memories.disabled"|"le\_chat.data.training\_enabled"|"le\_chat.data.training\_disabled"|"le\_chat.actions.external\_link"|"admin\_api\_key.created"|"admin\_api\_key.delete"|"api\_key.create"|"api\_key.rotate"|"api\_key.delete"|"api\_key\_policy.update"|"secret\_store.entry.create"|"secret\_store.entry.update"|"secret\_store.entry.delete"|"service\_account.create"|"service\_account.update"|"service\_account.delete"|"service\_account.client\_secret.create"|"service\_account.client\_secret.delete"|"service\_account.roles.set"|"workload\_identity.credential\_registration.create"|"workload\_identity.credential.create"|"trusted\_issuer.create"|"trusted\_issuer.update"|"trusted\_issuer.delete"|"agent.create"|"agent.delete"|"agent.update"|"skill.create"|"skill.delete"|"skill.enable"|"skill.disable"|"skill.update"|"skill.share"|"skill.unshare"|"skill.load"|"skill.force\_load"|"skill.version.create"|"plugin.create"|"plugin.update"|"plugin.delete"|"prompt.create"|"prompt.delete"|"prompt.update"|"prompt.version.create"|"knowledge\_base.create"|"knowledge\_base.delete"|"knowledge\_base.update"|"knowledge\_base.version.create"|"custom\_voice.create"|"custom\_voice.update"|"custom\_voice.delete"|"feature\_permission.override.created"|"feature\_permission.override.deleted"|"resource.share"|"resource.unshare"|"la\_plateforme.training.enabled"|"la\_plateforme.training.disabled"|"cloud\_runtime.app.created"|"cloud\_runtime.app.updated"|"cloud\_runtime.app.deleted"|"cloud\_runtime.app.paused"|"cloud\_runtime.app.resumed"|"cloud\_runtime.deployment.created"|"cloud\_runtime.deployment.succeeded"|"cloud\_runtime.deployment.canceled"|"cloud\_runtime.deployment.stopped"|"cloud\_runtime.deployment.failed"|"cloud\_runtime.deployment.autoscaled"|"cloud\_runtime.domain.created"|"cloud\_runtime.domain.updated"|"cloud\_runtime.domain.deleted"|"cloud\_runtime.secret.created"|"cloud\_runtime.secret.updated"|"cloud\_runtime.secret.deleted"|"cloud\_runtime.service.created"|"cloud\_runtime.service.paused"|"cloud\_runtime.service.resumed"|"cloud\_runtime.service.deleted"|"cloud\_runtime.service.manually\_scaled"|"cloud\_runtime.service.manual\_scaling\_deleted"|"cloud\_runtime.persistent\_volume.created"|"cloud\_runtime.persistent\_volume.deleted"|"cloud\_runtime.persistent\_volume.attached"|"cloud\_runtime.persistent\_volume.detached"|"fine\_tuning\_job.create"|"fine\_tuning\_job.cancel"|"batch\_job.create"|"batch\_job.cancel"|"batch\_job.delete"|"data\_capture.extract\_job.create"|"data\_capture.extract\_job.cancel"|"dataset.create"|"dataset.delete"|"library.create"|"library.delete"|"library.update"|"library.share"|"library.unshare"|"library.document.create"|"library.document.delete"|"library.document.bulk\_delete"|"library.document.update"|"library.document.reprocess"|"integration.connected"|"integration.disconnected"|"indexing.workflow.completed"|"indexing.deleted"|"connection.admin.setup\_index"|"connection.admin.deleted"|"integration.activated\_for\_org"|"integration.deactivated\_for\_org"|"integration.activated\_for\_workspace"|"integration.deactivated\_for\_workspace"|"integration.activated\_for\_user"|"integration.deactivated\_for\_user"|"integration.created"|"integration.updated"|"integration.deleted"|"integration.tool\_called"|"integration.tool\_activated"|"integration.tool\_deactivated"|"integration.credentials.created\_or\_updated"|"integration.credentials.deleted"|"integration.credentials.revoked"|"integration.credentials.revocation\_failed"|"integration.preferences.created\_or\_updated"|"integration.preferences.deleted"|"integration.authentication\_method.created\_or\_updated"|"integration.connection.created"|"integration.shared"|"integration.unshared"|"connectors\_gateway.tool\_called"|"connectors\_debugger.tool\_called"|"crawler.config.create"|"crawler.config.update"|"crawler.config.delete"|"crawler.run.create"|"crawler.run.cancel"|"web\_search.filter\_config.update"|"web\_search.filter\_domain.add"|"web\_search.filter\_domain.remove"|"web\_filters.config.update"|"web\_filters.domain.add"|"web\_filters.domain.remove"|"secrets\_manager.secret.created"|"secrets\_manager.secret.updated"|"secrets\_manager.secret.revealed"|"secrets\_manager.secret.metadata\_updated"|"secrets\_manager.secret.deleted"|"secrets\_manager.secret.version.deleted"|"secrets\_manager.secret.version.restored"|"rate\_limit.rule.create"|"rate\_limit.rule.update"|"rate\_limit.rule.delete"|"workflow.execution.started"|"workflow.execution.canceled"|"workflow.execution.terminated"|"workflow.execution.signal"|"workflow.execution.query"|"workflow.execution.update"|"workflow.worker.registered"|"workflow.schedule.created"|"workflow.schedule.updated"|"workflow.schedule.paused"|"workflow.schedule.resumed"|"workflow.schedule.deleted"|"workflow.schedule.triggered"|"workflow.archived"|"workflow.unarchived"|"workflow.deployment.authorized\_credential.granted"|"workflow.deployment.authorized\_credential.revoked"\>|null

Event types to include in the audit log results.

##### target\_type

array<"USER"|"USER\_GROUP"|"ORGANIZATION"|"WORKSPACE"|"API\_KEY"|"ADMIN\_API\_KEY"|"API\_KEY\_POLICY"|"SERVICE\_ACCOUNT"|"AGENT"|"SKILL"|"PLUGIN"|"PROMPT"|"KNOWLEDGE\_BASE"|"CUSTOM\_VOICE"|"DATASET"|"FINE\_TUNING\_JOB"|"BATCH\_JOB"|"DATA\_CAPTURE\_EXTRACT\_JOB"|"LE\_CHAT\_CONVERSATION"|"LE\_CHAT\_MEMORIES"|"LE\_CHAT\_FLASH\_ANSWERS"|"LE\_CHAT\_LOCALISATION"|"LE\_CHAT\_DATA"|"INVOICE"|"WALLET"|"MONTHLY\_LIMIT"|"WORKSPACE\_MONTHLY\_LIMIT"|"SHARED\_BUDGET"|"AUTO\_RECHARGE"|"PAYMENT\_METHOD"|"SUBSCRIPTION"|"BILLING\_INFO"|"LIBRARY"|"LIBRARY\_DOCUMENT"|"INTEGRATION"|"CONNECTORS\_GATEWAY"|"CONNECTORS\_DEBUGGER"|"FEATURE\_PERMISSION"|"SECRET\_STORE\_ENTRY"|"CRAWLER\_CONFIG"|"WEB\_SEARCH\_FILTER"|"WEB\_FILTERS"|"SHARED\_RESOURCE"|"RATE\_LIMIT\_RULE"|"APP"|"DEPLOYMENT"|"DOMAIN"|"PERSISTENT\_VOLUME"|"SECRET"|"SERVICE"|"TRUSTED\_ISSUER"|"WORKFLOW"|"SCHEDULE"\>|null

Target resource types to include in the audit log results.

##### actor\_user\_uuid

string|null

Filter logs by the UUID of the user who performed the action.

##### sort

"ascending"|"descending"

Sort order for audit log entries.

##### after

date-time|null

Return audit log entries after this time.

##### before

date-time|null

Return audit log entries before this time.

##### limit

integer

Maximum number of results to return.

200

Response Type

[array](https://docs.mistral.ai/api/endpoint/beta/admin/audit-logs#operation-users_api_admin_audit_logs_get_audit_logs_responses_auditlogout)
<[AuditLogOut](https://docs.mistral.ai/api/endpoint/beta/admin/audit-logs#operation-users_api_admin_audit_logs_get_audit_logs_responses_auditlogout)
\>

OK

#### AuditLogOut

{object}

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/audit-logs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/audit-logs \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "actor_metadata": [\
          "ipsum eiusmod"\
        ],\
        "actor_type": "HUMAN",\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "event_metadata": [\
          "consequat do"\
        ],\
        "event_type": "user.create",\
        "log_id": 87,\
        "target_metadata": [\
          "reprehenderit ut dolore"\
        ],\
        "target_type": "USER"\
      }\
    ]

    [\
      {\
        "actor_metadata": [\
          "ipsum eiusmod"\
        ],\
        "actor_type": "HUMAN",\
        "created_at": "2025-12-17T10:25:07.818693Z",\
        "event_metadata": [\
          "consequat do"\
        ],\
        "event_type": "user.create",\
        "log_id": 87,\
        "target_metadata": [\
          "reprehenderit ut dolore"\
        ],\
        "target_type": "USER"\
      }\
    ]
