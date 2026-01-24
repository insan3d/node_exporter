# node_exporter role

Installs and configures [node_exporter](https://github.com/prometheus/node_exporter) with `systemd` socket activation.

The controller downloads release archives from GitHub and caches them locally. Targets can be air-gapped.

Tested on Debian 13 (Trixie), expected to work on any `systemd`-enabled Linux.

## Requirements

- `systemd`-enabled Linux
- Ansible >= 2.20

## Usage

Minimal:

```yaml
- hosts: exporters
  roles:
    - role: node_exporter
```

Per-host versions:

```yaml
- hosts: exporters
  vars:
    node_exporter_version: "1.7.0"
  roles:
    - role: node_exporter
```

You can mix `latest` and pinned versions per host. The controller will cache all required artifacts and each host will install its requested version.

## Role variables

See `defaults/main.yml` for the full list.

| Variable | Default | Description |
|---------|---------|-------------|
| `node_exporter_version` | `latest` | Version to install |
| `node_exporter_os` | derived | Archive OS name |
| `node_exporter_arch` | derived | Archive arch name |
| `node_exporter_install_path` | `/usr/local/bin` | Install location |
| `node_exporter_cache_dir` | `/tmp/ansible-node_exporter` | Controller-side cache directory for archives |
| `node_exporter_textfile_dir` | `/var/lib/node_exporter/textfile_collector` | Textfile collector path |
| `node_exporter_additional_opts` | `[]` | Extra flags |
| `node_exporter_group` | `prometheus` | Group that owns exporter files |
| `node_exporter_group_manage` | `true` | Whether to manage the group |
| `node_exporter_user` | `node_exporter` | Service account |
| `node_exporter_user_manage` | `true` | Whether to manage the user |
| `node_exporter_listen` | `9100` | `systemd` socket listen address |

## Testing

Two Molecule scenarios are provided:

- `default`: installs latest
- `versioned`: installs a pinned version and verifies it

Commands:

```bash
make venv
make test
```

Clean up:

```bash
make clean
make clean-molecule
```

## License

MIT License.
