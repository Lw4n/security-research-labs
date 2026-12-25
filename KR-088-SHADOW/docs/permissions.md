Access Control and Permissions Register

Repository: QT-029
Project: Vortex Web Audit
Department: Web Development
Classification: Fictional CTF Training Data
Last reviewed: 2026-12-17
Registry status: Archived

Access roles
viewer: Read-only access to repository files, documentation and historical records.
contributor: Read access and permission to make changes in working branches. Cannot modify repository-wide permissions.
maintainer: Full repository administration, including access management, branch configuration and archival operations.
auditor: Read access to historical activity, permission records and audit reports.
administrator: Management of repository settings, user assignments and access policies.
User permissions
Username	Role	Repository	Status
marcos.valverde	contributor	QT-029	Active
daniel.roca	viewer	QT-029	Active
mvalverde-dev	contributor	QT-029	Active
infra.audit	auditor	QT-029	Active
system-admin	administrator	QT-029	Archived
marcos.valdivia	viewer	NX-014	External reference
operator-demo	viewer	QT-029	Disabled
Permission history
log
2026-02-08T08:00:11Z user=system action=initialize_permissions project=QT-029 result=success
2026-02-08T08:02:14Z user=system action=create_role role=viewer result=success
2026-02-08T08:02:19Z user=system action=create_role role=contributor result=success
2026-02-08T08:02:24Z user=system action=create_role role=maintainer result=success
2026-02-08T08:05:41Z user=system-admin action=assign_role target=marcos.valverde role=contributor result=success
2026-02-08T08:06:12Z user=system-admin action=assign_role target=daniel.roca role=viewer result=success
2026-02-08T08:07:33Z user=system-admin action=assign_role target=infra.audit role=auditor result=success

2026-03-12T09:14:22Z user=marcos.valverde action=read_permissions project=QT-029 result=success
2026-03-12T09:15:09Z user=daniel.roca action=read_permissions project=QT-029 result=success
2026-03-12T09:17:42Z user=infra.audit action=review_access project=QT-029 result=success
2026-03-12T09:20:11Z user=system action=permission_validation project=QT-029 result=success

2026-04-03T10:11:04Z user=system-admin action=review_role target=marcos.valverde result=unchanged
2026-04-03T10:12:31Z user=system-admin action=review_role target=daniel.roca result=unchanged
2026-04-03T10:14:08Z user=infra.audit action=export_permissions project=QT-029 result=success

2026-05-17T08:04:11Z user=marcos.valverde action=read project=QT-029 result=success
2026-05-17T08:05:02Z user=marcos.valverde action=branch_update project=QT-029 result=success
2026-05-17T08:06:18Z user=daniel.roca action=read project=QT-029 result=success
2026-05-17T08:07:41Z user=infra.audit action=review_permissions project=QT-029 result=success
2026-05-17T08:09:22Z user=system action=permission_sync project=QT-029 result=success

2026-06-02T09:15:31Z user=system-admin action=archive_review project=QT-029 result=success
2026-06-02T09:17:42Z user=infra.audit action=final_review project=QT-029 result=success
2026-06-02T09:19:11Z user=system action=repository_status project=QT-029 result=archived

2026-12-17T07:45:00Z user=marcos.valverde action=read project=QT-029 result=success
2026-12-17T07:46:00Z user=daniel.roca action=review project=QT-029 result=success
2026-12-17T08:02:00Z user=marcos.valdivia action=read project=NX-014 result=success
2026-12-17T08:14:22Z user=system action=permission_audit project=QT-029 result=warning
2026-12-17T08:14:25Z user=system action=registry_integrity project=QT-029 result=partial

Permission restrictions
Viewers cannot modify repository content.
Contributors can create and update working branches.
Contributors cannot change user roles or repository-wide settings.
Maintainers can manage repository configuration and user permissions.
Auditors can inspect historical records but cannot modify them.
Archived repositories retain historical permission records.
Disabled accounts cannot initiate new repository sessions.
Repository access notes
Marcos Valverde is registered as a contributor in QT-029.
His permissions do not include repository administration.
Daniel Roca is registered as a viewer.
The infra.audit account is reserved for documentation reviews.
The system-admin account appears in historical administrative records.
The appearance of Marcos Valdivia in NX-014 does not establish access to QT-029.
Final assessment

Repository: QT-029
Access policy: Defined
**Permission assignments
