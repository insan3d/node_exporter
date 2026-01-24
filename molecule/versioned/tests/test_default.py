def test_node_exporter_binary_exists(host):
    f = host.file("/usr/local/bin/node_exporter")
    assert f.exists
    assert f.is_file

def test_node_exporter_user_exists(host):
    u = host.user("node_exporter")
    assert u.exists

def test_node_exporter_service_active(host):
    s = host.service("node_exporter.service")
    assert s.is_enabled
    assert s.is_running


def test_node_exporter_version(host):
    requested_version = "1.7.0"
    cmd = host.run("/usr/local/bin/node_exporter --version")
    assert cmd.rc == 0
    assert requested_version in cmd.stdout


def test_node_exporter_metrics_endpoint(host):
    cmd = host.run("curl -s --fail http://127.0.0.1:9100/metrics")
    assert cmd.rc == 0
    assert "node_exporter_build_info" in cmd.stdout
