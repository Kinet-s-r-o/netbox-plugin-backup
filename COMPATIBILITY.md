# Compatibility matrix

| Plugin release | Minimum NetBox | Tested up to | Python |
| --- | --- | --- | --- |
| 0.7.x | 4.6.0 | 4.6.x | 3.12–3.14 |
| 0.6.x | 4.6.0 | 4.6.x | 3.12–3.14 |

The minimum is enforced by the plugin's `PluginConfig`. The hard maximum is kept wide
(`5.99.99`), because exceeding it disables the plugin and a failed import stops NetBox
itself. The table above lists what each release was actually **tested** on, which is
tracked in `netbox_config_backup/compatibility.py` (`TESTED_SERIES`). On a newer NetBox
the plugin still loads, logs a warning at start, and shows an "Untested NetBox version"
banner on the Overview page. A new NetBox minor or major release can change plugin
views, jobs, permissions, and model APIs (NetBox 5.0 also removes features deprecated
in 4.x), so run the procedure below before relying on it, then raise `TESTED_SERIES`.

Release `0.7.x` is tested against the `netboxcommunity/netbox:v4.6-5.0.2`
container image. Test a newer NetBox 4.6 container with the full migration,
system-check, unit-test, and smoke-test procedure before using it in
production.
