# Changelog

All notable changes to NetBox Config Backup are documented here. The project
uses semantic versioning; database migrations are forward-only and must never
be deleted from an installation which may already have applied them.

## [Unreleased]

### Fixed

- Users with a hand-made NetBox permission could open a revision but never view or
  download its configuration, because **Config artifact** was a private model and
  NetBox hides those from the Object permissions form. It is now selectable.
  Migration 0031 refreshes the stored object type, so the normal upgrade `migrate`
  step (which the NetBox Docker image runs on start when a migration is pending)
  applies it without a separate command.
  Secret-holding models stay private. Superusers and the command-created groups
  were unaffected.
- The Revisions list now has **View** and **Download** row actions, as the device
  Backup tab does. They appear only for revisions whose local copy is still
  available and which the user may open; the download links the native backup
  when one exists. Previously only **Delete** was offered there, even to superusers.
- SIAE SM-OS and older Cisco IOS devices failed with `HOST_KEY_FAILED` ("SSH
  host key verification failed") or a misleading `TIMEOUT` on installations that
  resolved Paramiko 5, which removed `ssh-rsa` host keys and SHA-1 key exchange.
  The plugin now declares `paramiko>=4.0,<5`.
- The SSH identity scan could not read appliances that offer only `3des-cbc` and
  `hmac-sha1`, so it silently found nothing. Its AsyncSSH fallback now enables
  those legacy algorithms for the pre-authentication host-key read only.
- Algorithm mismatches are reported as `SSH_NEGOTIATION_FAILED` instead of being
  mislabeled as a rejected host key or, when Netmiko wraps the error, as a TCP
  timeout.
- SSH host keys now shows why the last scan could not read a device, instead of
  looking as if no new keys exist.

- The Settings language selector keeps the save button wide enough for its label,
  including Slovak text, instead of letting the label overflow a shrinking button.
- Password-protected FTP recovery downloads now contain the verified backup files
  directly in one AES-256 ZIP, instead of wrapping the recovery ZIP in another ZIP.
  Native device archives and stored backup data remain unchanged.
- The Device Backup tab distinguishes stored revisions from historical backup
  activity, explains successful runs whose revisions were removed, and does not
  expose revision links hidden by object permissions.
- Configuration previews and diffs now follow NetBox's light/dark theme, with
  readable line numbers and plain code text instead of inline-code badges.
- Connection profile detail pages now render the computed SSH identity policy
  separately from database fields, fixing `FieldDoesNotExist` when opening a profile.
- Selecting multiple backup devices and choosing **Edit** now opens a real
  bulk-edit form instead of resolving the invalid `/targets/None` detail URL.
  Shared schedule settings are recalculated after the update.

### Changed

- The hard NetBox maximum is widened from 4.6.99 to 5.99.99 so a newer NetBox no longer
  disables the plugin. A separate tested-version marker (`compatibility.TESTED_SERIES`,
  currently 4.6) makes the plugin log a warning and show an "Untested NetBox version"
  banner on the Overview page when NetBox is newer than the verified series.

### Added

- The **Config Backup** heading in NetBox's side menu shows a red exclamation mark
  while a visible device has a failed backup, a remote storage needs attention, or a
  run is stuck. The matching menu items (Devices, Storages, Runs) show a red alert
  button with the count; Devices links to the failed devices. The state uses the
  same definitions as the Overview page, respects each user's object permissions,
  is cached for 30 seconds per user, and never breaks page rendering.
- Settings now includes driver-selection checkboxes with immediate effect on
  device/platform forms and backup execution. In-use drivers cannot be disabled;
  historical backups remain readable. Migration 0030 preserves existing behavior.
- Settings groups advanced controls into expandable sections with visible state
  summaries, while retaining reusable profiles, English/Slovak help, and permissions.
- Optional password-protected backup downloads. Administrators configure a
  write-only password in Settings; downloaded artifacts and FTP recovery
  packages are delivered in WinZip AES-256 archives without modifying Local or
  remote stored backups.

### Security

- The ZIP password is encrypted at rest with the plugin master key, included
  in atomic master-key rotation, omitted from public models and APIs, and never
  displayed after saving. When protection is enabled but the secret cannot be
  decrypted, downloads fail closed instead of returning plaintext.

## [0.7.1] - 2026-08-31

### Added

- Permission-aware manual revision deletion removes the selected revision's
  Local and FTP/NFS/SMB copies, deletes its artifact and replica metadata,
  safely reconnects revision history, and preserves Backup Run audit rows
  without a stale revision link.
- Storage detail pages now provide a complete, searchable, state-filtered, and
  paginated inventory of their tracked revision copies, including availability,
  remote path, transfer size, and integrity-related problem states.
- NetBox Device pages now include a permission-aware Backup tab with target
  status, recent runs, revision previews, and direct downloads of primary or
  native backup artifacts.

### Fixed

- The netbox-docker receiver overlay now applies the same plugin image and
  persistent backup volume to the web, worker, housekeeping, backup-worker,
  and optional receiver processes.
- Clean-install documentation now states explicitly that database migrations
  and static-file collection are required for both new installations and
  upgrades.
- Overview no longer remains highlighted on every plugin page, and backup
  device bulk deletion now completes synchronously instead of depending on a
  compatible background worker.
- Manual backups now fail fast when the dedicated worker is unavailable;
  queued runs can be cancelled from the UI, and stale reconciliation verifies
  the Redis job and a live queue worker instead of trusting a pending database
  row indefinitely.
- Settings and Help now load their stylesheet from a plugin-owned endpoint, so
  an unrelated `collectstatic` failure no longer leaves these pages unstyled.

### Changed

- Adding a backup device now uses the same target form and field structure as
  editing it. The device selector omits devices which already have a backup
  target; the former all-in-one Quick Setup remains available on its dedicated
  compatibility route.

## [0.7.0] - 2026-08-27

### Added

- UI-managed Local, FTP, NFS, and SMB3 storage profiles.
- Independent Local and remote retention profiles, previews, schedulers, and
  hard per-device history ceilings.
- FTP replication reconciliation, integrity audit, recovery downloads, and
  hostname-based immutable revision paths.
- English and Slovak plugin UI with English as the deployment default.
- Three explicit SSH identity policies: manual approval, trust on first use,
  and disabled verification.
- Unified SIAE workflow plus native backup support for Ceragon and RACOM
  device families.

### Changed

- Settings, Help, Quick Setup, and device forms use consistent terminology and
  hide deployment-only implementation details.
- The OOB address label now explains that it is a dedicated management IP.
- Remote storage retention is resolved independently for every destination.
- Release checks now cover supported Python versions, package contents,
  clean and upgrade migrations, default storage creation, and managed RBAC
  groups.

### Security

- Changed SSH identities are never trusted automatically. Replaced identities
  remain available as rejected audit records.
- Revision content and downloads remain protected by NetBox object
  permissions; credentials continue to be encrypted with AES-256-GCM.

### Upgrade notes

- Run all migrations through `0028` and run
  `config_backup_create_rbac_groups` again after upgrading.
- Review every connection profile's SSH identity policy before enabling
  automatic backups.
- Run a read-only integrity audit before enabling remote retention cleanup.

## [0.6.0] - 2026-08-26

- Initial packaged release of the backup pipeline, drivers, scheduling,
  retention, FTP replication, RBAC, notifications, and recovery tooling.
