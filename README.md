# `insan3d.node_exporter`

Installs and configures
[`node_exporter`](https://github.com/prometheus/node_exporter) using `systemd`
socket activation.

This role downloads release archives from GitHub to the Ansible controller, not
to target hosts. The cached archive is reused across executions and across
hosts. This is important for **air-gapped** networks of on-premise
installations.

This role can optionally create and manage the `node_exporter` user and
`prometheus` group. This behavior is configurable, allowing integration with
environments that pre-provision users (e.g., LDAP, system images, container
baselines).

Tested only on Debian 13 Trixie, but should work on any systemd-enabled OS.

## Requirements

- Systemd-enabled Linux system
- Ansible ≥ 2.14

## Role Variables

See `defaults/main.yml` for full list.

| Variable | Default | Description |
|---------|---------|-------------|
| `node_exporter_version` | `latest` | Version to install |
| `node_exporter_install_path` | `/usr/local/bin` | Install location |
| `node_exporter_textfile_dir` | `/var/lib/node_exporter/textfile_collector` | Textfile collector path |
| `node_exporter_additional_opts` | `[]` | Extra flags |
| `node_exporter_group` | `prometheus` | Name of the system group to own exporter files |
| `node_exporter_group_manage` | `true` | Whether the role should create/remove the group |
| `node_exporter_user` | `node_exporter` | System account used to run the service |
| `node_exporter_user_manage` | `true` | Whether the role should create/remove the user |

## License

MIT License.
